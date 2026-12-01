"""General controller registers (source: modbus/aerosmartm/allgemein.yaml)."""

from __future__ import annotations

from datetime import datetime

from .model import AerosmartComponent, uint32


class General(AerosmartComponent):
    """General controller registers."""

    wochentag = uint32(1174, source_key="aerosmartm_wochentag")

    # Software Version
    software_version = uint32(
        1156, source_key="aerosmartm_software_version", description="Software Version"
    )

    # Gerätetyp
    device_type = uint32(
        5000, source_key="aerosmartm_device_type", description="Gerätetyp"
    )

    # Relaiskontakt: EXT (LU)
    relaykontakt_ext_lu = uint32(
        252,
        value_kind="boolean",
        source_key="aerosmartm_relaykontakt_ext_lu",
        description="Relaiskontakt: EXT (LU)",
    )

    # Revisionstüre
    revisionstuer = uint32(
        226,
        value_kind="boolean",
        source_key="aerosmartm_revisionstuer",
        description="Revisionstüre",
    )

    # Uhrzeit
    time = uint32(5212, source_key="aerosmartm_time", description="Uhrzeit")

    # Uhrzeit und Datum verschicken
    send_date_time = uint32(
        5442,
        source_key="aerosmartm_send_date_time",
        description="Uhrzeit und Datum verschicken",
    )

    # Datum
    date = uint32(5210, source_key="aerosmartm_date", description="Datum")

    @property
    def clock(self) -> datetime | None:
        """Return the controller's local wall time without a time zone."""
        raw_date = self.date
        raw_time = self.time
        if raw_date is None or raw_time is None:
            return None

        # The controller encodes its date as DDMMYYYY and its time as HHMMSS.
        day_month, year = divmod(raw_date, 10_000)
        day, month = divmod(day_month, 100)
        hour_minute, second = divmod(raw_time, 100)
        hour, minute = divmod(hour_minute, 100)
        try:
            return datetime(year, month, day, hour, minute, second)
        except ValueError:
            return None
