---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup-ctor.html"
source_sha256: 09e72b845fdcbd3f0c1b2357f42d34600c1ebb90df6012aa2955cc9a1ce8e86c
---

# BatchRendererGroup Constructor

## Declaration

```csharp
public BatchRendererGroup(Rendering.BatchRendererGroup.OnPerformCulling cullingCallback,
IntPtr userContext);
```

## Declaration

```csharp
public BatchRendererGroup(Rendering.BatchRendererGroupCreateInfo info);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cullingCallback | Unity calls this callback when this BatchRendererGroup performs culling. |
| userContext | Optional callback argument. A pointer to custom data. |
| info | Struct is used to initialize BatchRendererGroup. |

### Description

Constructor for a BatchRendererGroup object.
