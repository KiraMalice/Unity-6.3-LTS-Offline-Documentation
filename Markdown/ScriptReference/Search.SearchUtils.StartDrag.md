---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.StartDrag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.StartDrag.html"
source_sha256: 89f98a4966d459f80a7a3a8778d18d1eaa78d6c02a982d5367f1f255c7cf3620
---

# [SearchUtils](Search.SearchUtils.md).StartDrag

## Declaration

```csharp
public static void StartDrag(Object[] objects,
string label);
```

## Declaration

```csharp
public static void StartDrag(Object[] objects,
string[] paths,
string label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Drag label. |
| objects | Objects being dragged. |
| paths | Asset paths being dragged. |

### Description

Utility function used to initiate a drag operation from a search view.

See [SearchProvider.startDrag](Search.SearchProvider-startDrag.md).
