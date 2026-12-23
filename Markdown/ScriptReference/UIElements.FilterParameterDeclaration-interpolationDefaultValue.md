---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.FilterParameterDeclaration-interpolationDefaultValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.FilterParameterDeclaration-interpolationDefaultValue.html"
source_sha256: 2eeefbc9cac4aa30662c0c1a24f2f9aa2844776766520b108dc9cf354456c0b3
---

# [FilterParameterDeclaration](UIElements.FilterParameterDeclaration.md).interpolationDefaultValue

## Declaration

```csharp
public UIElements.FilterParameter interpolationDefaultValue;
```

### Description

Default value when interpolating between two filters with missing declarations.

Example: Transition from source filter "blur(2px)" to destination "blur(2px) invert(80%)" would
insert a default "invert(0%)" filter in the source declaration.
