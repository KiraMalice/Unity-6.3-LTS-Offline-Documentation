---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WebGL-dataCaching.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WebGL-dataCaching.html"
source_sha256: 1f123619d3168977ffe063bacd516ef8e475e9443b47f8bb9a46fa3ff18ea13c
---

# [PlayerSettings.WebGL](PlayerSettings.WebGL.md).dataCaching

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool dataCaching;
```

### Description

Enables automatic caching of unityweb files.

When set to true, this automatically caches your content unityweb files on the users machine so they will not have to be re-downloaded on subsequent runs. Caching is implemented using the IndexedDB API provided by the browser. Some browsers may implement restrictions around this, such as asking the user for permission to cache data over a specific size.
