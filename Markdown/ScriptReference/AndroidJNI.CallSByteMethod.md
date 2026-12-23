---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallSByteMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallSByteMethod.html"
source_sha256: 71641f13724a0284ce6058864c2cf9620ff99513c501889d316393119412602c
---

# [AndroidJNI](AndroidJNI.md).CallSByteMethod

## Declaration

```csharp
public static sbyte CallSByteMethod(IntPtr obj,
IntPtr methodID,
jvalue[] args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
