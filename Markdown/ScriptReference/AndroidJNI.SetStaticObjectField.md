---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.SetStaticObjectField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.SetStaticObjectField.html"
source_sha256: be17a31bce015e2dabcc161d32b3b52a64e218451a9f9428b55bc4349ad2b075
---

# [AndroidJNI](AndroidJNI.md).SetStaticObjectField

## Declaration

```csharp
public static void SetStaticObjectField(IntPtr clazz,
IntPtr fieldID,
IntPtr val);
```

### Description

Sets the value of a static field in the specified object.

The value to set is a reference to either a `java.lang.Object`, or a subclass thereof.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
