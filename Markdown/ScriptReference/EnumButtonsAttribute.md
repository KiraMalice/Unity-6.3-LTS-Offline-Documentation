---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EnumButtonsAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EnumButtonsAttribute.html"
source_sha256: d065e453e4d6899a081039650fe2bac15cb746d5ccba97fcbf02a3a15be0655a
---

# EnumButtonsAttribute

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

Attribute to enable editing an enum with a [ToggleButtonGroup](UIElements.ToggleButtonGroup.md).

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;

public enum Position
{
    First,
    Second,
    Third
}

[Flags]
public enum DaysOfWeek
{
    None = 0,
    Sunday = 1 << 0,
    Monday = 1 << 1,
    Tuesday = 1 << 2,
    Wednesday = 1 << 3,
    Thursday = 1 << 4,
    Friday = 1 << 5,
    Saturday = 1 << 6,

    Weekdays = Monday | Tuesday | Wednesday | Thursday | Friday,
    Weekend = Saturday | Sunday,
}

public class EnumExample : MonoBehaviour
{
    [EnumButtons]
    public Position number;

    [EnumButtons]
    public DaysOfWeek days;

    [EnumButtons]
    public List<Position> numbersList;
}
```

### Properties

| Property | Description |
| --- | --- |
| [includeObsolete](EnumButtonsAttribute-includeObsolete.md) | Whether to display obsolete enum values? |

### Constructors

| Constructor | Description |
| --- | --- |
| [EnumButtonsAttribute](EnumButtonsAttribute-ctor.md) | Attribute to enable editing an enum with a ToggleButtonGroup. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
