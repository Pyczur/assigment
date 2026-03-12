import os


class Config:
    # Flask session settings
    SECRET_KEY = os.getenv("FLASK_SECRET_KEY", "student-project-secret-key")

    # Use this exact runtime path as requested.
    GEOTIFF_PATH = r"D:\Egyetem\MSc\II. Semester\Programming for geoinformatics\Practice\assigment\S2_NDVI2.tif"

    # Simple admin credentials for a student project
    ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin123")

    # Location of lightweight presentation settings
    PRESENTATION_CONFIG_PATH = os.path.join("app", "data", "presentation_config.json")

    # GeoTIFF report data (single source of truth for displayed metadata/statistics)
    GEOTIFF_REPORT = {
        "summary": {
            "layer_interpretation": "Likely NDVI (Normalized Difference Vegetation Index) raster.",
            "image_size": "1968 x 1681 pixels",
            "bands": "1",
            "data_type": "float32",
        },
        "metadata": {
            "driver": "GTiff",
            "crs": "EPSG:32634",
            "epsg": "32634",
            "bounds": "left=428,490.000000, bottom=5,121,840.000000, right=448,170.000000, top=5,138,650.000000",
            "pixel_size": "x=10.00000000, y=-10.00000000 (absolute: 10.00000000, 10.00000000)",
            "transform": (
                "| 10.00, 0.00, 428490.00|\n"
                "| 0.00,-10.00, 5138650.00|\n"
                "| 0.00, 0.00, 1.00|"
            ),
            "nodata_value": "None",
            "coverage_size_note": "Approximate coverage size: 19.680 km (W-E) x 16.810 km (S-N)",
        },
        "missing_empty_pixels": [
            {
                "band": "1",
                "missing_px": "67323",
                "missing_percent": "2.0350%",
                "nodata_matches": "0",
                "masked_px": "0",
                "nan_px": "67323",
            },
            {
                "band": "All bands total",
                "missing_px": "67323",
                "missing_percent": "2.0350%",
                "nodata_matches": "-",
                "masked_px": "-",
                "nan_px": "-",
            },
        ],
        "statistics": [
            {
                "band": "1",
                "valid_px": "3240885",
                "min": "-0.192846",
                "max": "0.610682",
                "mean": "0.171835",
            }
        ],
        "warning": "None detected.",
    }
