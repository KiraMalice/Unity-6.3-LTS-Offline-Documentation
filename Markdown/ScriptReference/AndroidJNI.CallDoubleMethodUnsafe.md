---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallDoubleMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallDoubleMethodUnsafe.html"
source_sha256: e765da2181fd98abb7ad0444172cbc48fc3ca12895e3ba946705c92a02efaa97
---

# [AndroidJNI](AndroidJNI.md).CallDoubleMethodUnsafe

## Declaration

```csharp
public static double CallDoubleMethodUnsafe(IntPtr obj,
IntPtr methodID,
jvalue* args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
