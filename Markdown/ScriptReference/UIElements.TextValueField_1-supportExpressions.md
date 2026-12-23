---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TextValueField_1-supportExpressions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TextValueField_1-supportExpressions.html"
source_sha256: df635a07b076e2784ec40441ef7cda1d276fa81a8747c1d04ee3d14511241e32
---

# [TextValueField<T0>](UIElements.TextValueField_1.md).supportExpressions

## Declaration

```csharp
public bool supportExpressions;
```

### Description

Indicates whether the field supports expressions that can be evaluated into a value.

Expressions are mathematical or logical constructs, such as "1+1" or "5"2", which can be processed
to produce a result. When this property is enabled, the field accepts additional characters
required for expressions (e.g., '+', '-', '"', '/', etc.), expanding its functionality beyond the typical restrictions
of a text field that might otherwise only allow digits.
