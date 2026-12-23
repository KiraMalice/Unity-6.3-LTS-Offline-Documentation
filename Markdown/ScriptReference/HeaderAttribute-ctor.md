---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HeaderAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HeaderAttribute-ctor.html"
source_sha256: b7f994717ab0c0788f722e3c3548c6e5a063a53ea3b5277710623f3ec3071c62
---

# HeaderAttribute Constructor

## Declaration

```csharp
public HeaderAttribute(string header);
```

### Parameters

| Parameter | Description |
| --- | --- |
| header | The header text. |

### Description

Add a header above some fields in the Inspector.

This header is only displayed when the field is visible in the Inspector. If the field is private or decorated with a [HideInInspector](HideInInspector.md) attribute, it does not display.
