---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MenuItem-validate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MenuItem-validate.html"
source_sha256: 73bfbf33ba2b8e24c30afbe9ad6ddad6cedfc7997a488b96f99c8e5537bf6123
---

# [MenuItem](MenuItem.md).validate

## Declaration

```csharp
public bool validate;
```

### Description

Whether the method decorated by this instance of the menu item attribute is a validate function.

This field stores the value set by the `isValidateFunction` parameter passed to the constructor. The field is public only for the benefit of Unity systems. Initialize it via the constructor parameter and don't modify it again.
