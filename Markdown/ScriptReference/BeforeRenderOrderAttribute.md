---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BeforeRenderOrderAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BeforeRenderOrderAttribute.html"
source_sha256: 610e845138e9ba6b350c53072a2a5177ee5884978c8f3af352410f15a6b6c36c
---

# BeforeRenderOrderAttribute

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Use this BeforeRenderOrderAttribute when you need to specify a custom callback order for Application.onBeforeRender.

[Application.onBeforeRender](Application-onBeforeRender.md) will reorder all registered events recievers and call them in order, from lowest to highest, based on this attribute. No attribute represents an order of 0.

### Properties

| Property | Description |
| --- | --- |
| [order](BeforeRenderOrderAttribute-order.md) | The order, lowest to highest, that the Application.onBeforeRender event recievers will be called in. |

### Constructors

| Constructor | Description |
| --- | --- |
| [BeforeRenderOrderAttribute](BeforeRenderOrderAttribute-ctor.md) | When applied to methods, specifies the order called during Application.onBeforeRender events. |
