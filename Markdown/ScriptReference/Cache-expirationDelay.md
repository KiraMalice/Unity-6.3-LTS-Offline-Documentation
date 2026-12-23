---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cache-expirationDelay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cache-expirationDelay.html"
source_sha256: 516a80da7c71f589294b92a7b6d92bae618cab408d9a35d8522628914cb62a14
---

# [Cache](Cache.md).expirationDelay

## Declaration

```csharp
public int expirationDelay;
```

### Description

The number of seconds that an AssetBundle may remain unused in the cache before it is automatically deleted.

This value defaults to 150 days (12,960,000 seconds).
Lower values will cause the cache to be cleaned more aggressively in order to minimize disk storage usage. The delay cannot be set greater than 12,960,000 seconds.
