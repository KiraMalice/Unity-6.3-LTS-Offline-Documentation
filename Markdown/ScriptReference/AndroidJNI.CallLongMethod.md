---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallLongMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallLongMethod.html"
source_sha256: c87d711e6c461f1ad1f70749c95046a7ca73387dc83ad2512d67164cabb449ed
---

# [AndroidJNI](AndroidJNI.md).CallLongMethod

## Declaration

```csharp
public static long CallLongMethod(IntPtr obj,
IntPtr methodID,
jvalue[] args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
