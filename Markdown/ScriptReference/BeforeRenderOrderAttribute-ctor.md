---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BeforeRenderOrderAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BeforeRenderOrderAttribute-ctor.html"
source_sha256: 906b44cad2d1782836696d46a37f98fc0511d5d437dc2505e832b61c58cc5ac0
---

# BeforeRenderOrderAttribute Constructor

## Declaration

```csharp
public BeforeRenderOrderAttribute(int order);
```

### Parameters

| Parameter | Description |
| --- | --- |
| order | The sorting order, sorted lowest to highest. |

### Description

When applied to methods, specifies the order called during Application.onBeforeRender events.
