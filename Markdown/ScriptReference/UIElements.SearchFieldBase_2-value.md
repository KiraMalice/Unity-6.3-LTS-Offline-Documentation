---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.SearchFieldBase_2-value.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.SearchFieldBase_2-value.html"
source_sha256: 5f7995c6059457cb382f8b4cb45f088922c37cd332e0c59168a27ce302bb6675
---

# [SearchFieldBase<T0,T1>](UIElements.SearchFieldBase_2.md).value

## Declaration

```csharp
public T value;
```

### Description

The object currently being exposed by the field.

If the new value is different from the current value, this method notifies registered callbacks with a ChangeEvent\_1.
