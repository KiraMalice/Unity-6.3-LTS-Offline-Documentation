---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.Add.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.Add.html"
source_sha256: 0f5ef600777de4bbbbbc7de3a7dc74e19f79012fc378fc8873cf0462c9e36b8e
---

# [VisualElement](UIElements.VisualElement.md).Add

## Declaration

```csharp
public void Add(UIElements.VisualElement child);
```

### Parameters

| Parameter | Description |
| --- | --- |
| child | The child element to add to the content container. |

### Description

Adds an element to the [contentContainer](UIElements.VisualElement-contentContainer.md) of this element.

Adds the child element to the [hierarchy](UIElements.VisualElement-hierarchy.md) if this element is the content container; otherwise, adds the child element to the content container of this element.
  
Exits without performing any action if the child element is `null`.
  
Throws an InvalidOperationException if the contentContainer is `null`.
  
  
The following example shows how to add a [Button](UIElements.Button.md) to a visual element.

```csharp
using UnityEngine;
using UnityEngine.UIElements;

[UxmlElement]
public partial class MyElement : VisualElement
{
    public MyElement()
    {
        var button = new Button { name = "my-button", text = "Click me!" };
        button.clicked += ButtonClicked;

        // Add the button to the visual element
        Add(button);
    }

    void ButtonClicked()
    {
        Debug.Log("Button clicked!");
    }
}
```
