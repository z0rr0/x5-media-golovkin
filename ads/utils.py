from pathlib import Path

from .models import Banner


def _extension_from_file(name: str) -> str:
    return Path(name).suffix.lstrip(".").lower()


def campaign_banner_stats(campaign_ids):
    # TODO: (PERF-3) Загружает ВСЕ баннеры кампаний без пагинации — при большом количестве баннеров это N+1 на стероидах. Лучше использовать агрегацию через annotate/Count и Subquery
    stats = {cid: {"count": 0, "formats": set()} for cid in campaign_ids}
    rows = Banner.objects.filter(ad__campaign_id__in=campaign_ids).values(
        "ad__campaign_id", "file"
    )
    for row in rows:
        campaign_id = row["ad__campaign_id"]
        stats[campaign_id]["count"] += 1
        ext = _extension_from_file(row["file"])
        if ext:
            stats[campaign_id]["formats"].add(ext)
    return stats


def ad_banner_stats(ad_ids):
    stats = {ad_id: {"count": 0, "formats": set()} for ad_id in ad_ids}
    rows = Banner.objects.filter(ad_id__in=ad_ids).values("ad_id", "file")
    for row in rows:
        ad_id = row["ad_id"]
        stats[ad_id]["count"] += 1
        ext = _extension_from_file(row["file"])
        if ext:
            stats[ad_id]["formats"].add(ext)
    return stats
