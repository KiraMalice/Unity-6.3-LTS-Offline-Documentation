---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.SetActivePseudoState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.SetActivePseudoState.html"
source_sha256: c646223aa8123db2bd5bba5f0d815ee267570d5576ef3f9563767af11f1c8fc7
---

# [VisualElement](UIElements.VisualElement.md).SetActivePseudoState

## Declaration

```csharp
public void SetActivePseudoState(bool value);
```

### Description

Sets whether or not this element is displayed as being active.

If set to true, this element will match the `:active` pseudo-class.
  
  
Some elements, like the [Button](UIElements.Button.md), use this method internally
to reflect changes to their internal state. Calling this method on those elements
may have no effect or only result in a temporary change in their displayed styles.
