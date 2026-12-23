---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedObject.UpdateIfRequiredOrScript.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedObject.UpdateIfRequiredOrScript.html"
source_sha256: 36017ac3d37a719ffdadcb4c5b22452da2d6521361450484677a4daa2aa47956
---

# [SerializedObject](SerializedObject.md).UpdateIfRequiredOrScript

## Declaration

```csharp
public bool UpdateIfRequiredOrScript();
```

### Description

Update serialized object's representation, only if the object has been modified since the last call to Update or if it is a script.

In which case it is not safe to assume that SetDirty has been called. Return true if an Update was done.
