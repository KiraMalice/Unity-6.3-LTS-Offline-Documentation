---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement-contentContainer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement-contentContainer.html"
source_sha256: e231f458186491860d8bd86b36e1772d442ed05da50719802131110a58a2e154
---

# [VisualElement](UIElements.VisualElement.md).contentContainer

## Declaration

```csharp
public UIElements.VisualElement contentContainer;
```

### Description

Logical container where child elements are added.
If a child is added to this element, the child is added to this element's content container instead.

When iterating over the [VisualElement.Children](UIElements.VisualElement.Children.md) of an element, the
element's content container hierarchy is used instead of the element itself.
This can lead to unexpected results, such as elements being ignored by the navigation events
if they are not directly in the content container's hierarchy. Refer to [IFocusRing](UIElements.IFocusRing.md) for more information.
If the content container is the same as the element itself, child elements are added directly to the element.
This is true for most elements but can be overridden by more complex types.  
  
 The [ScrollView](UIElements.ScrollView.md), for example, has a content container that is different from itself.
In that case, child elements added to the scroll view are added to its content container element instead.
While the physical parent ([VisualElement.Hierarchy.parent](UIElements.VisualElement.Hierarchy-parent.md)) of the child elements is the
scroll view's content container element, their logical parent ([VisualElement.parent](UIElements.VisualElement-parent.md))
still refers to the scroll view itself.
Since some of the scroll view's focusable children are not part of its logical hierarchy, like its
[Scroller](UIElements.Scroller.md) elements, these focusable children are not considered by default when using
sequential navigation.
Refer to
[How can I change what element is focused next](../Manual/UIE-faq-event-and-input-system.md)
for an example of a workaround solution if the default navigation rules don't correspond to your needs.
  
  
Additional resources: [VisualElement.hierarchy](UIElements.VisualElement-hierarchy.md), [VisualElement.Children](UIElements.VisualElement.Children.md)
