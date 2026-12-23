---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QueryParameters-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QueryParameters-ctor.html"
source_sha256: 2b2b260b1ecd4e449df9d84cda48e00b9bfd841f1c870edd63f7a5fdbf3f238a
---

# QueryParameters Constructor

## Declaration

```csharp
public QueryParameters(int layerMask,
bool hitMultipleFaces,
QueryTriggerInteraction hitTriggers,
bool hitBackfaces);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerMask | A [LayerMask](LayerMask.md) that is used to selectively filter which colliders are considered when casting a ray. |
| hitMultipleFaces | Whether raycast batch query should hit multiple faces. |
| hitTriggers | Whether queries hit Triggers by default. |
| hitBackfaces | Whether physics queries should hit back-face triangles. |

### Description

Struct used to set up parameters for queries: [RaycastCommand](RaycastCommand.md), [BoxcastCommand](BoxcastCommand.md), [CapsulecastCommand](CapsulecastCommand.md), [SpherecastCommand](SpherecastCommand.md).
