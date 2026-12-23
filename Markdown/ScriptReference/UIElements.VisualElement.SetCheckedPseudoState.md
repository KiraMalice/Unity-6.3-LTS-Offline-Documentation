---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.SetCheckedPseudoState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.SetCheckedPseudoState.html"
source_sha256: 38ddca6c3adc1b8add4962ef57dbb019dddeaa34456feb9095ec5d9b625ef605
---

# [VisualElement](UIElements.VisualElement.md).SetCheckedPseudoState

## Declaration

```csharp
public void SetCheckedPseudoState(bool value);
```

### Description

Sets whether or not this element is displayed as being checked.

If set to true, this element will match the `:checked` pseudo-class.
  
  
Some elements, like the [Toggle](UIElements.Toggle.md), use this method internally
to reflect changes to their internal state. Calling this method on those elements
may have no effect or only result in a temporary change in their displayed styles.
