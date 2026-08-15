# Email-style metadata profile
# Chapter 15, listing lst:ch13-email-metadata-profile

def email_metadata_profile(df):
    """Profile an email or ticket export before reading message bodies."""
    d = df.copy()
    d["sent_at"] = pd.to_datetime(d["sent_at"], utc=True, errors="coerce")
    d["day"] = d["sent_at"].dt.floor("D")

    return {
        "rows": len(d),
        "missing_message_id": int(d["message_id"].isna().sum()),
        "duplicate_message_id": int(d["message_id"].duplicated().sum()),
        "missing_sent_at": int(d["sent_at"].isna().sum()),
        "unique_senders": int(d["from"].nunique(dropna=True)),
        "unique_threads": int(d["thread_id"].nunique(dropna=True)),
        "date_min": d["sent_at"].min(),
        "date_max": d["sent_at"].max(),
        "top_senders": d["from"].value_counts().head(10),
        "daily_volume": d.groupby("day").size(),
    }
