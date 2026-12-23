---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallShortMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallShortMethod.html"
source_sha256: 554983db8b8dfed6e619d06080d198d12068fbe55e762c0a8206a60067379038
---

# [AndroidJNI](AndroidJNI.md).CallShortMethod

## Declaration

```csharp
public static short CallShortMethod(IntPtr obj,
IntPtr methodID,
jvalue[] args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
