---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetObjectField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetObjectField.html"
source_sha256: 18f20668d2db9dbfedded83d0f1c62fe2cc239dd66bc14a567c7dcc7d505aa71
---

# [AndroidJNI](AndroidJNI.md).GetObjectField

## Declaration

```csharp
public static IntPtr GetObjectField(IntPtr obj,
IntPtr fieldID);
```

### Description

Returns the value of an instance (nonstatic) field of an object.

The result is a reference to a `java.lang.Object`, or a subclass thereof.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
