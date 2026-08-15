# Streaming for aggregations larger than memory
# Chapter 16, listing lst:ch13-streaming-aggregations-larger-than-memory

# Streaming processes in chunks rather than materialising the whole
# frame. It works for scans, filters, projections, and many group-bys;
# operations needing a global view (some sorts, some joins) fall back
# to the in-memory path, so verify rather than assume.
result = lazy.collect(streaming=True)
