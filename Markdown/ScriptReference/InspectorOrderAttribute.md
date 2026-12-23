---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/InspectorOrderAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/InspectorOrderAttribute.html"
source_sha256: 63bbe1af01edf221c19b7ca8d5a33f6d627a028fe03bf8e2851c6094e1d08ea8
---

# InspectorOrderAttribute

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

Shows sorted enum values in the Inspector enum UI dropdowns i.e. [EditorGUI.EnumPopup](EditorGUI.EnumPopup.md), PropertyField etc. This attribute can be applied to enum types only.

Note: this attribute affects enum UI order only, not the behavior.

```csharp
using UnityEngine;

public class SortedEnumExample : MonoBehaviour
{
    // Sorts enum by value in descending order
    [InspectorOrder(InspectorSort.ByValue, InspectorSortDirection.Descending)]
    public enum SortedByValueExample
    {
        SecondItem = 2,
        ThirdItem = 3,
        FirstItem = 1
    }

    // Sorts enum by name in ascending order
    [InspectorOrder()]
    public enum SortedByNameExample
    {
        SecondItem,
        ThirdItem,
        FirstItem
    }

    public SortedByValueExample sortedByValueExample;
    public SortedByNameExample sortedByNameExample;
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [InspectorOrderAttribute](InspectorOrderAttribute-ctor.md) | Default constructor initializes the attribute for enum to be shown sorted in UI dropdowns. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
