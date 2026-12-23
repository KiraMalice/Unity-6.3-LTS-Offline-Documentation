---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetStaticStringField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetStaticStringField.html"
source_sha256: 79c0c8b52cee064758c5ac42ab86934a3cf4899317054fdd40544f480fd4a45b
---

# [AndroidJNI](AndroidJNI.md).GetStaticStringField

## Declaration

```csharp
public static string GetStaticStringField(IntPtr clazz,
IntPtr fieldID);
```

### Description

Returns the value of a static field of an object.

This is a convenience function that calls GetStaticObjectField() with the same parameters, but creates a managed string from the result.  
  
Additional resources: [AndroidJNI.GetStaticObjectField](AndroidJNI.GetStaticObjectField.md)
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
