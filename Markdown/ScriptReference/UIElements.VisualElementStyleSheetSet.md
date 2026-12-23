---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElementStyleSheetSet.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElementStyleSheetSet.html"
source_sha256: 90013b3d86d57355284089046c9a56ec9757720aba241c937e49e74172a0a6a2
---

# VisualElementStyleSheetSet

struct in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

This structure manipulates the set of [StyleSheet](UIElements.StyleSheet.md) objects attached to the owner [VisualElement](UIElements.VisualElement.md).

[VisualElementStyleSheetSet](UIElements.VisualElementStyleSheetSet.md) instances can't be created directly.
Use the [VisualElement.styleSheets](UIElements.VisualElement-styleSheets.md) property accessor to work with the style sheets of an element.

### Properties

| Property | Description |
| --- | --- |
| [count](UIElements.VisualElementStyleSheetSet-count.md) | Number of style sheets attached to the owner element. |
| [this[int]](UIElements.VisualElementStyleSheetSet.Index_operator.md) | Reads the value at the specified index in the list of StyleSheet objects attached of the element |

### Public Methods

| Method | Description |
| --- | --- |
| [Add](UIElements.VisualElementStyleSheetSet.Add.md) | Adds a style sheet for the owner element. |
| [Clear](UIElements.VisualElementStyleSheetSet.Clear.md) | Removes all style sheets for the owner element. |
| [Contains](UIElements.VisualElementStyleSheetSet.Contains.md) | Looks for the specified StyleSheet |
| [Equals](UIElements.VisualElementStyleSheetSet.Equals.md) | Compares instances of the VisualElementStyleSheetSet struct for equality. |
| [Insert](UIElements.VisualElementStyleSheetSet.Insert.md) | Adds a style sheet for the owner element at a specified index |
| [Remove](UIElements.VisualElementStyleSheetSet.Remove.md) | Removes a style sheet for the owner element. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](UIElements.VisualElementStyleSheetSet-operator_ne.md) | Compares instances of the VisualElementStyleSheetSet struct for inequality. |
| [operator ==](UIElements.VisualElementStyleSheetSet-operator_eq.md) | Compares instances of the VisualElementStyleSheetSet struct for equality. |
