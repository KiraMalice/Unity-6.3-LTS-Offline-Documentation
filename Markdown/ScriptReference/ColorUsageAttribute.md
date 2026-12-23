---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ColorUsageAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ColorUsageAttribute.html"
source_sha256: b3be10d24156e0bffd68b34971076947678fe4c33db4a9302ec2f2af34442d04
---

# ColorUsageAttribute

class in
UnityEngine

/

Inherits from:[PropertyAttribute](PropertyAttribute.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Attribute used to configure the usage of the ColorField and Color Picker for a color.

Use this attribute on a Color to configure the Color Field and Color Picker to show/hide the alpha value and whether to treat the color as a HDR color or as a normal LDR color.

### Properties

| Property | Description |
| --- | --- |
| [hdr](ColorUsageAttribute-hdr.md) | If set to true the Color is treated as a HDR color. |
| [showAlpha](ColorUsageAttribute-showAlpha.md) | If false then the alpha bar is hidden in the ColorField and the alpha value is not shown in the Color Picker. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ColorUsageAttribute](ColorUsageAttribute-ctor.md) | Attribute for Color fields. Used for configuring the GUI for the color. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
