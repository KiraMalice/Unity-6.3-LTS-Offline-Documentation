---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.RadioButtonGroup-choices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.RadioButtonGroup-choices.html"
source_sha256: 4de134f1095fa97a15e4bf6eee73841e2c22e19db64786097234039265539309
---

# [RadioButtonGroup](UIElements.RadioButtonGroup.md).choices

## Declaration

```csharp
public IEnumerable<string> choices;
```

### Description

The list of available choices in the group.

Writing to this property removes existing [RadioButton](UIElements.RadioButton.md) elements, except those added explicitly
to hierarchy, and re-creates them to display the new list.
