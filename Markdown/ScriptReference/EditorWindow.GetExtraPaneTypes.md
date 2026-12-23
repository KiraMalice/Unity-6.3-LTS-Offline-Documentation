---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.GetExtraPaneTypes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.GetExtraPaneTypes.html"
source_sha256: c7837ec68403db76b26da9350e815b348490ae87564c47e27626a4e96252d07b
---

# [EditorWindow](EditorWindow.md).GetExtraPaneTypes

## Declaration

```csharp
public IEnumerable<Type> GetExtraPaneTypes();
```

### Returns

**IEnumerable<Type>**
The extra types of EditorWindow associated with the current window.

### Description

Gets the extra types of EditorWindow associated with the current window.

By default, there are no extra types. Derived EditorWindow can override this method to
provide extra types. For each of these types, an entry is added to the `Add Tab` menu of the window.
