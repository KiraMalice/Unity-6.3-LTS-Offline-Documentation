---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement-resolvedStyle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement-resolvedStyle.html"
source_sha256: 7fda6d41039870aabaa97206f6256904871521d070b82270ee62430428c3c71d
---

# [VisualElement](UIElements.VisualElement.md).resolvedStyle

## Declaration

```csharp
public UIElements.IResolvedStyle resolvedStyle;
```

### Description

The final rendered style values of a visual element, as it's rendered in the current frame.(Read Only)

Use `resolvedStyle` to find the actual rendered styling of a [VisualElement](UIElements.VisualElement.md) in the
current frame, such as style values for width, height, and colors. You can get
the resolved style value of an element to make layout decisions, troubleshoot styling issues,
or ensure visual consistency across different platforms.
  
  
The final rendered style is computed from applied classes, inherited styles from ancestors, and
inline styles defined in UXML or C# code. Therefore, the resolved style might be different from what
you set through the [VisualElement.style](UIElements.VisualElement-style.md) property, depending on the other styles applied to the element.
  
  
To get the resolved style when the geometry changes, register a callback to the [GeometryChangedEvent](UIElements.GeometryChangedEvent.md) event.
If the element's geometry remains unchanged, consider adding a [scheduler](UIElements.IVisualElementScheduler.md) to periodically check the element's
resolved style. You can also poll the value during the [MonoBehaviour.LateUpdate](MonoBehaviour.LateUpdate.md) phase at runtime if you have access to MonoBehaviours.
  
  
For a list of all the style properties supported by UI Toolkit, refer to [USS properties reference](../Manual/UIE-USS-Properties-Reference.md).
  
  
For more information about how to use this property and an example of how style changes when layout updates,
refer to [Apply styles in C# scripts](../Manual/UIE-apply-styles-with-csharp.md).
  
  
Additional resources: [VisualElement.style](UIElements.VisualElement-style.md), [VisualElement.customStyle](UIElements.VisualElement-customStyle.md)

```csharp
 // Get the resolved width of the element.
 float width = element.resolvedStyle.width;
```
