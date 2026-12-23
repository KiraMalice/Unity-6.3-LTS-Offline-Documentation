---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Caching.MarkAsUsed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Caching.MarkAsUsed.html"
source_sha256: 15ecf750af2609787c2c8c680ad968ba1627f1d691298f09ba5cdcdd4599e5e4
---

# [Caching](Caching.md).MarkAsUsed

## Declaration

```csharp
Obsolete 


public static bool MarkAsUsed(string url,
int version);
```

### Description

Bumps the timestamp of a cached file to be the current time.

This allows you to keep files in the cache even if you are not explicitly loading them.
Returns true if the url is cached.
