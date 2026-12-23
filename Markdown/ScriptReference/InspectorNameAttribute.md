---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/InspectorNameAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/InspectorNameAttribute.html"
source_sha256: 021c594b1c54cf57ccdbde3082ab7c17ccbc02b4a89da21e9b9ce097b0ab5f0a
---

# InspectorNameAttribute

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

Use this attribute on enum value declarations to change the display name shown in the Inspector.

Additional resources: [SerializedProperty.enumDisplayNames](SerializedProperty-enumDisplayNames.md)

```csharp
using UnityEngine;

public enum ModelImporterIndexFormat
{
    Auto = 0,
    [InspectorName("16 bits")]
    UInt16 = 1,
    [InspectorName("32 bits")]
    UInt32 = 2,
}
```

Using an empty string inserts a separator instead.

```csharp
    [InspectorName("")]
```

### Properties

| Property | Description |
| --- | --- |
| [displayName](InspectorNameAttribute-displayName.md) | Name to display in the Inspector. |

### Constructors

| Constructor | Description |
| --- | --- |
| [InspectorNameAttribute](InspectorNameAttribute-ctor.md) | Specify a display name for an enum value. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
