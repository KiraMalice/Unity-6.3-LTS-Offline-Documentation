---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticByteMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticByteMethod.html"
source_sha256: c6e4212d28eb7ed7b943cacfe0889f2e11c14d9f267e194b0eb9a72421bbd7bf
---

**Method group is Obsolete**

# [AndroidJNI](AndroidJNI.md).CallStaticByteMethod

## Declaration

```csharp
Obsolete 


public static byte CallStaticByteMethod(IntPtr clazz,
IntPtr methodID,
jvalue[] args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

AndroidJNI.CallStaticByteMethod is obsolete. Use [AndroidJNI.CallStaticSByteMethod](AndroidJNI.CallStaticSByteMethod.md) instead.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
