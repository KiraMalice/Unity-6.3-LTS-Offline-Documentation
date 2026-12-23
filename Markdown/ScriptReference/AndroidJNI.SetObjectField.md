---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.SetObjectField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.SetObjectField.html"
source_sha256: 4fd396d05a5d30e6055e70bd5e917aae5291264189d318d49f2c88b58e0cd61a
---

# [AndroidJNI](AndroidJNI.md).SetObjectField

## Declaration

```csharp
public static void SetObjectField(IntPtr obj,
IntPtr fieldID,
IntPtr val);
```

### Description

Sets the value of an instance field of the specified object.

The value to set is a reference to either a `java.lang.Object`, or a subclass thereof.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
