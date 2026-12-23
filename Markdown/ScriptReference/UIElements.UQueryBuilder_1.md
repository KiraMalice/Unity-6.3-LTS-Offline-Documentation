---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UQueryBuilder_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UQueryBuilder_1.html"
source_sha256: 6d4418bc7dd459bf35925511491059f9f6b577c63e61a8c7bb27059ab3767c9d
---

# UQueryBuilder<T0>

struct in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Utility Object that constructs a set of selection rules to be run on a root visual element.

A generic class that allows you to build queries for UI elements of type T.
You can refine queries using selectors like name, class, and other conditions.
It enables you to search for elements and execute the query on any VisualElement, making it easier to navigate
and filter the VisualElement tree in large UIs, by type, name, class, and hierarchy conditions.  
  
 For more information, refer to the [UQuery manual page](../Manual/UIE-UQuery.md).
  
  
The following example demonstrates how to use UQueryBuilder to find certain elements in a UI hierarchy and iterate over them:

```csharp
using UnityEngine;
using UnityEngine.UIElements;

public class UQueryBuilderExample : MonoBehaviour
{
    public UIDocument uiDocument;

    private void OnEnable()
    {
        // Get the root visual element
        var root = uiDocument.rootVisualElement;

        // Example query: Find all buttons with a specific class name
        var buttonQuery = new UQueryBuilder<Button>(root)
            .Class("my-button-class")
            .Build();

        // Iterate over those buttons and add click handlers
        buttonQuery.ForEach(button => button.clicked += () => OnButtonClick(button));

        // Another query: Find all labels that are descendants of elements with the class "container"
        var labelQuery = new UQueryBuilder<Label>(root)
            .Descendents<VisualElement>("container")
            .Build();

        // Change the text color of each label found
        labelQuery.ForEach(label => label.style.color = Color.green);
    }

    private void OnButtonClick(Button button)
    {
        Debug.Log($"Button with name {button.name} clicked.");
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [UQueryBuilder\_1](UIElements.UQueryBuilder_1-ctor.md) | Initializes a QueryBuilder. |

### Public Methods

| Method | Description |
| --- | --- |
| [Active](UIElements.UQueryBuilder_1.Active.md) | Selects all elements that are active. |
| [AtIndex](UIElements.UQueryBuilder_1.AtIndex.md) | Convenience overload, shorthand for Build().AtIndex(). |
| [Build](UIElements.UQueryBuilder_1.Build.md) | Compiles the selection rules into a UQueryState<T0> object. |
| [Checked](UIElements.UQueryBuilder_1.Checked.md) | Selects all elements that are checked. |
| [Children](UIElements.UQueryBuilder_1.Children.md) | Selects all direct child elements of elements matching the previous rules. |
| [Class](UIElements.UQueryBuilder_1.Class.md) | Selects all elements with the specified class in the class list, as specified with the class attribute in a UXML file or added with VisualElement.AddToClassList method. |
| [Descendents](UIElements.UQueryBuilder_1.Descendents.md) | Selects all elements, recursively, that are descendants of currently matching ancestors. |
| [Enabled](UIElements.UQueryBuilder_1.Enabled.md) | Selects all elements that are enabled. |
| [First](UIElements.UQueryBuilder_1.First.md) | Convenience overload, shorthand for Build().First(). |
| [Focused](UIElements.UQueryBuilder_1.Focused.md) | Selects all elements that are focused. |
| [ForEach](UIElements.UQueryBuilder_1.ForEach.md) | Convenience overload, shorthand for Build().ForEach(). |
| [Hovered](UIElements.UQueryBuilder_1.Hovered.md) | Selects all elements that are hovered. |
| [Last](UIElements.UQueryBuilder_1.Last.md) | Convenience overload, shorthand for Build().Last(). |
| [Name](UIElements.UQueryBuilder_1.Name.md) | Selects element with this name. |
| [NotActive](UIElements.UQueryBuilder_1.NotActive.md) | Selects all elements that are not active. |
| [NotChecked](UIElements.UQueryBuilder_1.NotChecked.md) | Selects all elements that not checked. |
| [NotEnabled](UIElements.UQueryBuilder_1.NotEnabled.md) | Selects all elements that are not enabled. |
| [NotFocused](UIElements.UQueryBuilder_1.NotFocused.md) | Selects all elements that don't currently own the focus. |
| [NotHovered](UIElements.UQueryBuilder_1.NotHovered.md) | Selects all elements that are not hovered. |
| [NotVisible](UIElements.UQueryBuilder_1.NotVisible.md) | Selects all elements that are not visible. |
| [OfType](UIElements.UQueryBuilder_1.OfType.md) | Selects all elements of the specified Type (eg: Label, Button, ScrollView, etc). |
| [ToList](UIElements.UQueryBuilder_1.ToList.md) | Convenience method. shorthand for Build().ToList. |
| [Visible](UIElements.UQueryBuilder_1.Visible.md) | Selects all elements that are visible. |
| [Where](UIElements.UQueryBuilder_1.Where.md) | Selects all elements satifying the predicate. |
