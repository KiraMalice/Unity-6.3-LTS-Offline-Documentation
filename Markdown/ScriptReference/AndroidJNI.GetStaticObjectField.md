---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetStaticObjectField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetStaticObjectField.html"
source_sha256: 4964fce3a6f2e1f0dc3bd9c3227154825703d433b0aef7be6abcd890f2c3fee4
---

# [AndroidJNI](AndroidJNI.md).GetStaticObjectField

## Declaration

```csharp
public static IntPtr GetStaticObjectField(IntPtr clazz,
IntPtr fieldID);
```

### Description

Returns the value of a static field of an object.

The result is a reference to a `java.lang.Object`, or a subclass thereof.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
