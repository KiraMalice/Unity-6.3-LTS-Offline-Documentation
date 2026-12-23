---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedObject.CopyFromSerializedPropertyIfDifferent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedObject.CopyFromSerializedPropertyIfDifferent.html"
source_sha256: 3a7d55e6f6a171ce467311c916c19c5784e243c36d1ed67723d4bd215b976d9b
---

# [SerializedObject](SerializedObject.md).CopyFromSerializedPropertyIfDifferent

## Declaration

```csharp
public bool CopyFromSerializedPropertyIfDifferent(SerializedProperty prop);
```

### Description

Copies a changed value from a SerializedProperty to the corresponding serialized property on the serialized object.

The value is only copied to the object if it differs.
