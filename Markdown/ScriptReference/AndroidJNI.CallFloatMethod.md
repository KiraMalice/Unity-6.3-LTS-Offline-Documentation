---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallFloatMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallFloatMethod.html"
source_sha256: b3c7270ac598f9081cae2fc38eb9b237c655823cc1cef9499e8a8f5efcc1d0ec
---

# [AndroidJNI](AndroidJNI.md).CallFloatMethod

## Declaration

```csharp
public static float CallFloatMethod(IntPtr obj,
IntPtr methodID,
jvalue[] args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
