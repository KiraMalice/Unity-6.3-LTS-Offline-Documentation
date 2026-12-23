---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallByteMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallByteMethod.html"
source_sha256: 8f7a42abcb80a75c8818053a67c797ee46ee02c8e6d2dcd767def5d26e6051ae
---

**Method group is Obsolete**

# [AndroidJNI](AndroidJNI.md).CallByteMethod

## Declaration

```csharp
Obsolete 


public static byte CallByteMethod(IntPtr obj,
IntPtr methodID,
jvalue[] args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

AndroidJNI.CallByteMethod is obsolete. Use [AndroidJNI.CallSByteMethod](AndroidJNI.CallSByteMethod.md) instead.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
