---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticObjectMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticObjectMethod.html"
source_sha256: c904ae52d68715c7564c02443cb937d9e7855d740a74ad67cbad70768ae03ff8
---

# [AndroidJNI](AndroidJNI.md).CallStaticObjectMethod

## Declaration

```csharp
public static IntPtr CallStaticObjectMethod(IntPtr clazz,
IntPtr methodID,
jvalue[] args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

This method returns a reference to a `java.lang.Object`, or a subclass thereof.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
