---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PropertyName-operator_eq.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PropertyName-operator_eq.html"
source_sha256: b2dc08069947b1c6a57a196b4d2c4a4e65921b4b0e6c211dedc20c3f5a267b12
---

# [PropertyName](PropertyName.md).operator ==

## Declaration

```csharp
public static bool operator ==(PropertyName lhs,
PropertyName rhs);
```

### Description

Determines whether two specified PropertyName have the same string value. Because two PropertyNames initialized with the same string value always have the same name index, we can simply perform a comparison of two ints to find out if the string value equals.
