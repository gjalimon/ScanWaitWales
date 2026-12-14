"""Find hospitals for ScanWait Wales using Postcodes.io + pre-calculated travel CSV.

1. Validate and geocode the Welsh postcode via Postcodes.io.
2. Keep only hospitals that offer the chosen scan.
3. Rank hospitals by straight-line Haversine distance and keep the nearest three.
4. Look up pre-calculated driving and walking distance & duration from
   scanwaitwales_travel.csv (no external routing API required).
"""

from __future__ import annotations

import logging
from pathlib import Path
import sys

sys.dont_write_bytecode = True

from typing import Any
from urllib.parse import quote

import numpy as np
import pandas as pd
import requests

LOGGER = logging.getLogger(__name__)

FLASK_APP_DIR = Path(__file__).resolve().parent.parent
if str(FLASK_APP_DIR) not in sys.path:
    sys.path.insert(0, str(FLASK_APP_DIR))

from scan_config import SCAN_SERVICE_MAP  # noqa: E402

HOSPITAL_DATA_FILE = (
    FLASK_APP_DIR
    / "reference_datasets"
    / "selected_hospitals_services_coordinates.csv"
)

# Adjust path if you store scanwaitwales_travel.csv elsewhere (e.g. reference_datasets/)
TRAVEL_DATA_CANDIDATES = [
    FLASK_APP_DIR / "reference_datasets" / "scanwaitwales_travel.csv",
    FLASK_APP_DIR / "scanwaitwales_travel.csv",
]

PUBLIC_HOSPITAL_COLUMNS = [
    "Hospital Name",
    "Hospital Name (Welsh)",
    "Postcode",
    "Health board",
    "driving_distance",
    "driving_duration",
    "walking_distance",
    "walking_duration",
    "_distance_miles",
]

REQUIRED_TRAVEL_COLUMNS = {
    "origin_postcode",
    "hospital_name",
    "driving_miles",
    "driving_seconds",
    "walking_miles",
    "walking_seconds",
}


class PostcodeServiceUnavailable(RuntimeError):
    """Raised when Postcodes.io cannot be reached or returns an invalid reply."""


def _normalise_postcode(postcode: str) -> str:
    """Normalise postcodes to uppercase with all whitespace removed for lookup."""
    return "".join(str(postcode or "").upper().split())


def _require_columns(
    dataframe: pd.DataFrame,
    required_columns: set[str],
    filename: str,
) -> None:
    """Verify that a CSV has the required columns."""
    missing_columns = required_columns - set(dataframe.columns)
    if missing_columns:
        raise ValueError(
            f"{filename} is missing required columns: "
            + ", ".join(sorted(missing_columns))
        )


def load_hospital_data() -> pd.DataFrame:
    """Load the canonical hospital coordinates and service table."""
    hospitals = pd.read_csv(HOSPITAL_DATA_FILE)

    _require_columns(
        hospitals,
        {
            "Hospital Name",
            "Postcode",
            "Health board",
            "lat",
            "long",
        },
        HOSPITAL_DATA_FILE.name,
    )

    duplicate_hospital_names = hospitals["Hospital Name"].duplicated(keep=False)
    if duplicate_hospital_names.any():
        duplicate_names = sorted(
            hospitals.loc[duplicate_hospital_names, "Hospital Name"]
            .astype(str)
            .unique()
        )
        raise ValueError(
            f"{HOSPITAL_DATA_FILE.name} contains duplicate hospital names: "
            + ", ".join(duplicate_names)
        )

    hospitals["lat"] = pd.to_numeric(hospitals["lat"], errors="coerce")
    hospitals["long"] = pd.to_numeric(hospitals["long"], errors="coerce")
    return hospitals


def _resolve_travel_csv_path() -> Path | None:
    """Return the path to scanwaitwales_travel.csv if present."""
    for candidate in TRAVEL_DATA_CANDIDATES:
        if candidate.is_file():
            return candidate
    return None


def load_travel_lookup() -> dict[tuple[str, str], dict[str, float | None]]:
    """Load pre-calculated travel metrics from scanwaitwales_travel.csv into a lookup dict."""
    csv_path = _resolve_travel_csv_path()
    if csv_path is None:
        LOGGER.warning(
            "scanwaitwales_travel.csv not found in expected locations: %s",
            [str(p) for p in TRAVEL_DATA_CANDIDATES],
        )
        return {}

    lookup: dict[tuple[str, str], dict[str, float | None]] = {}
    usecols = list(REQUIRED_TRAVEL_COLUMNS)

    for chunk in pd.read_csv(csv_path, usecols=usecols, chunksize=250_000):
        _require_columns(chunk, REQUIRED_TRAVEL_COLUMNS, csv_path.name)
        for row in chunk.itertuples(index=False):
            pc_key = _normalise_postcode(row.origin_postcode)
            hosp_key = str(row.hospital_name or "").strip()
            if not pc_key or not hosp_key:
                continue

            lookup[(pc_key, hosp_key)] = {
                "driving_miles": (
                    float(row.driving_miles) if pd.notna(row.driving_miles) else None
                ),
                "driving_seconds": (
                    float(row.driving_seconds) if pd.notna(row.driving_seconds) else None
                ),
                "walking_miles": (
                    float(row.walking_miles) if pd.notna(row.walking_miles) else None
                ),
                "walking_seconds": (
                    float(row.walking_seconds) if pd.notna(row.walking_seconds) else None
                ),
            }

    LOGGER.info("Loaded %d travel routes from %s", len(lookup), csv_path.name)
    return lookup


HOSPITALS = load_hospital_data()
TRAVEL_LOOKUP = load_travel_lookup()


def get_welsh_hospital_name(english_name: str) -> str:
    """Return the Welsh name for a hospital, or the English name if not found."""
    if "Hospital Name (Welsh)" not in HOSPITALS.columns:
        return english_name
    match = HOSPITALS.loc[
        HOSPITALS["Hospital Name"] == english_name,
        "Hospital Name (Welsh)",
    ]
    if match.empty:
        return english_name
    return str(match.iloc[0])


def lookup_postcode(postcode: str) -> dict[str, Any]:
    """Validate a Welsh postcode via Postcodes.io and return its coordinates."""
    normalised_postcode = _normalise_postcode(postcode)
    if not normalised_postcode:
        raise ValueError("Please enter a postcode.")

    encoded_postcode = quote(normalised_postcode, safe="")
    postcode_url = f"https://api.postcodes.io/postcodes/{encoded_postcode}"

    try:
        response = requests.get(postcode_url, timeout=5)
    except requests.RequestException as error:
        raise PostcodeServiceUnavailable(
            "The postcode service is currently unavailable."
        ) from error

    if response.status_code == 404:
        raise ValueError("The postcode could not be found.")

    try:
        response.raise_for_status()
    except requests.HTTPError as error:
        raise PostcodeServiceUnavailable(
            "The postcode service returned an error."
        ) from error

    try:
        result = response.json().get("result")
    except ValueError as error:
        raise PostcodeServiceUnavailable(
            "The postcode service returned an invalid response."
        ) from error

    if not result:
        raise ValueError("No information was found for that postcode.")

    if result.get("country") != "Wales":
        raise ValueError("Please enter a postcode in Wales.")

    latitude = result.get("latitude")
    longitude = result.get("longitude")
    if latitude is None or longitude is None:
        raise ValueError("Coordinates were not available for that postcode.")

    return {
        "postcode": result.get("postcode", normalised_postcode),
        "latitude": float(latitude),
        "longitude": float(longitude),
        "health_board": result.get("nhs_ha") or "Health board unavailable",
    }


def _eligible_hospitals(scan_choice: str) -> pd.DataFrame:
    """Keep only hospitals that offer the chosen scan."""
    if scan_choice not in SCAN_SERVICE_MAP:
        raise ValueError("Please select a valid scan.")

    scan_columns = SCAN_SERVICE_MAP[scan_choice]
    missing_columns = [
        column for column in scan_columns if column not in HOSPITALS.columns
    ]
    if missing_columns:
        raise ValueError(
            "The scan availability file is missing columns: "
            + ", ".join(missing_columns)
        )

    availability_values = HOSPITALS[scan_columns].apply(
        pd.to_numeric,
        errors="coerce",
    )
    offers_scan = availability_values.fillna(0).gt(0).any(axis=1)

    eligible_hospitals = HOSPITALS.loc[offers_scan].copy()
    eligible_hospitals = eligible_hospitals.drop_duplicates(
        subset=["Hospital Name"]
    )

    if eligible_hospitals.empty:
        raise ValueError("No hospitals were found for that scan.")

    return eligible_hospitals


def _add_straight_line_distance(
    hospitals: pd.DataFrame,
    user_latitude: float,
    user_longitude: float,
) -> pd.DataFrame:
    """Measure the straight-line Haversine distance (miles) to each hospital."""
    results = hospitals.dropna(subset=["lat", "long"]).copy()
    if results.empty:
        raise ValueError(
            "No coordinate data is available for hospitals offering this scan."
        )

    user_latitude_radians = np.radians(float(user_latitude))
    user_longitude_radians = np.radians(float(user_longitude))

    hospital_latitudes = np.radians(results["lat"].to_numpy(dtype=float))
    hospital_longitudes = np.radians(results["long"].to_numpy(dtype=float))

    latitude_difference = hospital_latitudes - user_latitude_radians
    longitude_difference = hospital_longitudes - user_longitude_radians

    haversine_value = (
        np.sin(latitude_difference / 2) ** 2
        + np.cos(user_latitude_radians)
        * np.cos(hospital_latitudes)
        * np.sin(longitude_difference / 2) ** 2
    )
    haversine_value = np.clip(haversine_value, 0, 1)

    angular_distance = 2 * np.arctan2(
        np.sqrt(haversine_value),
        np.sqrt(1 - haversine_value),
    )

    earth_radius_miles = 3958.7613
    results["_distance_miles"] = earth_radius_miles * angular_distance
    return results


def format_miles(miles: float | int | None) -> str:
    """Format distance in miles to one decimal place (e.g. '12.4 mi')."""
    if miles is None:
        return "Unavailable"
    try:
        val = float(miles)
    except (TypeError, ValueError):
        return "Unavailable"
    if np.isnan(val) or val < 0:
        return "Unavailable"
    return f"{val:.1f} mi"


def format_duration(seconds: float | int | None) -> str:
    """Convert seconds into '1 hr 32min', '2 hrs 15min' (>= 1 hr), or '32 min' (< 1 hr)."""
    if seconds is None:
        return "Unavailable"
    try:
        secs = float(seconds)
    except (TypeError, ValueError):
        return "Unavailable"
    if np.isnan(secs) or secs < 0:
        return "Unavailable"

    total_minutes = int(round(secs / 60.0))
    hours = total_minutes // 60
    mins = total_minutes % 60
    if hours > 0:
        hr_label = "hr" if hours == 1 else "hrs"
        return f"{hours} {hr_label} {mins}min"
    return f"{mins} min"


def _add_precalculated_travel_information(
    hospitals: pd.DataFrame,
    postcode: str,
) -> pd.DataFrame:
    """Populate driving/walking distance and duration from pre-calculated CSV lookup."""
    results = hospitals.copy()
    pc_key = _normalise_postcode(postcode)

    for column_name in (
        "driving_distance",
        "driving_duration",
        "walking_distance",
        "walking_duration",
    ):
        results[column_name] = "Unavailable"

    for index, hospital in results.iterrows():
        hosp_name = str(hospital.get("Hospital Name") or "").strip()
        entry = TRAVEL_LOOKUP.get((pc_key, hosp_name))
        if not entry:
            continue

        results.at[index, "driving_distance"] = format_miles(entry.get("driving_miles"))
        results.at[index, "driving_duration"] = format_duration(
            entry.get("driving_seconds")
        )
        results.at[index, "walking_distance"] = format_miles(entry.get("walking_miles"))
        results.at[index, "walking_duration"] = format_duration(
            entry.get("walking_seconds")
        )

    return results


def _public_hospital_records(hospitals: pd.DataFrame) -> list[dict[str, Any]]:
    """Prepare hospital records for Jinja templates."""
    available_columns = [
        column_name
        for column_name in PUBLIC_HOSPITAL_COLUMNS
        if column_name in hospitals.columns
    ]
    return hospitals[available_columns].to_dict(orient="records")


def get_nearest_hospitals(
    postcode: str,
    scan_choice: str,
    limit: int = 3,
) -> dict[str, Any]:
    """Return the nearest hospitals that offer the chosen scan with pre-calculated travel info."""
    if limit < 1:
        raise ValueError("The hospital limit must be at least 1.")

    postcode_details = lookup_postcode(postcode)
    eligible_hospitals = _eligible_hospitals(scan_choice)

    ranked_hospitals = _add_straight_line_distance(
        eligible_hospitals,
        postcode_details["latitude"],
        postcode_details["longitude"],
    )

    nearest_hospitals = ranked_hospitals.nsmallest(
        limit,
        "_distance_miles",
    ).copy()

    nearest_hospitals = _add_precalculated_travel_information(
        nearest_hospitals,
        postcode_details["postcode"],
    )

    return {
        "mode": "nearest",
        "postcode": postcode_details["postcode"],
        "health_board": postcode_details["health_board"],
        "hospitals": _public_hospital_records(nearest_hospitals),
    }


def get_hospitals_offering_scan(scan_choice: str) -> dict[str, Any]:
    """Return every hospital that offers the chosen scan sorted A-to-Z."""
    eligible_hospitals = _eligible_hospitals(scan_choice)
    eligible_hospitals = eligible_hospitals.sort_values(
        "Hospital Name",
        key=lambda names: names.astype(str).str.casefold(),
    )

    return {
        "mode": "all",
        "postcode": None,
        "health_board": None,
        "hospitals": _public_hospital_records(eligible_hospitals),
    }