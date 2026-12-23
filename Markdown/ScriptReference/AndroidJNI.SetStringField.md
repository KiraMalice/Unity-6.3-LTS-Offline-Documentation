---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.SetStringField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.SetStringField.html"
source_sha256: 2a98ff38cfe9baab055342c8bcd55c1ecd714ed225b7088e32a8d6e1cd996d24
---

# [AndroidJNI](AndroidJNI.md).SetStringField

## Declaration

```csharp
public static void SetStringField(IntPtr obj,
IntPtr fieldID,
string val);
```

### Description

Sets the value of an instance field of the specified object.

This is a convenience function that calls SetObjectField() with the same parameters, but performs the necessary marshalling of the string value.  
  
Additional resources: [AndroidJNI.SetObjectField](AndroidJNI.SetObjectField.md).
