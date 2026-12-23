---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RangeAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RangeAttribute-ctor.html"
source_sha256: 4c8a4c0701bbcab58f12f92e35c1c34506b2943b6748de3c1d6ea3a8076e57d4
---

# RangeAttribute Constructor

## Declaration

```csharp
public RangeAttribute(float min,
float max);
```

### Parameters

| Parameter | Description |
| --- | --- |
| min | The minimum allowed value. |
| max | The maximum allowed value. |

### Description

Attribute used to make a float or int variable in a script be restricted to a specific range.

When this attribute is used, the float or int will be shown as a slider in the Inspector instead of the default number field.
