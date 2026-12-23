---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabase-autoFlush.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabase-autoFlush.html"
source_sha256: 49e7f80ac9170a1761a6213c2b6e9cd334755940279ba1929962bbf6b12e62e7
---

# [PropertyDatabase](Search.PropertyDatabase.md).autoFlush

## Declaration

```csharp
public bool autoFlush;
```

### Description

Boolean indicating if the [PropertyDatabase](Search.PropertyDatabase.md) will update the backing file automatically or not.

When set to true, the [PropertyDatabase](Search.PropertyDatabase.md) will update the backing file automatically when there are no more changes applied on the [PropertyDatabase](Search.PropertyDatabase.md). By default, the delay between changes to trigger an automatic update is 5 seconds.
