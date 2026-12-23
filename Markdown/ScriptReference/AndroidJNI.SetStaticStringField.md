---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.SetStaticStringField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.SetStaticStringField.html"
source_sha256: 49fbdc629869c394d6b64bd5778ca7b2f4962f33704f419a4a7b49c125a126bf
---

# [AndroidJNI](AndroidJNI.md).SetStaticStringField

## Declaration

```csharp
public static void SetStaticStringField(IntPtr clazz,
IntPtr fieldID,
string val);
```

### Description

Sets the value of a static field in the specified object.

This is a convenience function that calls SetStaticObjectField() with the same parameters, but performs the necessary marshalling of the string value.  
  
Additional resources: [AndroidJNI.SetStaticObjectField](AndroidJNI.SetStaticObjectField.md).
