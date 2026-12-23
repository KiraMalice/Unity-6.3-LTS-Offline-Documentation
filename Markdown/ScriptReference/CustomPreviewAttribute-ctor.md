---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomPreviewAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomPreviewAttribute-ctor.html"
source_sha256: 714f5be6dd60f0804a6baa42cb86c8136681fa35c0346909e0aaa05b48a4f7a4
---

# CustomPreviewAttribute Constructor

## Declaration

```csharp
public CustomPreviewAttribute(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type you want to create a custom preview for. |

### Description

Tells a DefaultPreview which class it's a preview for.

When you make a custom preview, you need put this attribute on the preview class.
