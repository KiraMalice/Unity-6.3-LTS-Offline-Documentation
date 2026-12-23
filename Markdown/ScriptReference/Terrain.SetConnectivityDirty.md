---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain.SetConnectivityDirty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain.SetConnectivityDirty.html"
source_sha256: c426b1d750b7d1f84d97a5ca4dfcc58bc5ba6f2cd34200c92a2fb5864334a3eb
---

# [Terrain](Terrain.md).SetConnectivityDirty

## Declaration

```csharp
public static void SetConnectivityDirty();
```

### Description

Marks the current connectivity status as invalid.

Use this method after adding / removing terrain tiles to inform the terrain that the connectivity needs to be rebuilt.
