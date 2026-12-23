---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetStringField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetStringField.html"
source_sha256: e2ef4b49dd6bef419b2aa3664ae62793aaea8faa0377260c031646a28fb8c650
---

# [AndroidJNI](AndroidJNI.md).GetStringField

## Declaration

```csharp
public static string GetStringField(IntPtr obj,
IntPtr fieldID);
```

### Description

Returns the value of an instance (nonstatic) field of an object.

This is a convenience function that calls GetObjectField() with the same parameters, but creates a managed string from the result.  
  
Additional resources: [AndroidJNI.GetObjectField](AndroidJNI.GetObjectField.md).
