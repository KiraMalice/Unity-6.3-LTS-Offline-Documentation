---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TextValueField_1-formatString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TextValueField_1-formatString.html"
source_sha256: 355213edb2c82cecfbf0b6e2358878be000f6d15f74219a6139ccbe03551938d
---

# [TextValueField<T0>](UIElements.TextValueField_1.md).formatString

## Declaration

```csharp
public string formatString;
```

### Description

The format string used to define how numeric values are displayed.
The string follows standard .NET formatting conventions.

The supported numeric formats string (using `0` as an example) are:
  
- `"0.#"`: Displays the numeric value with up to one decimal place,
omitting trailing zeros. For example, `3.5` becomes `3.5` and
`3.0` becomes `3`.
  
-`"0.00"`: Ensures the numeric value is displayed with exactly two decimal
places. For example, `3.5` is displayed as `3.50` and `3` as
`3.00`.
  
-`"0"`: Displays only the integer part of a numeric value, rounding if
necessary. For example, `3.5` becomes `4` and `3.0` becomes `3`.
