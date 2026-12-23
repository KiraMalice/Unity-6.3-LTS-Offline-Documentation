---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallBooleanMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallBooleanMethodUnsafe.html"
source_sha256: 437c5a321eeafa1f59ce6f6d18353f0fdc56bb19f0d693c9ae9454b1e858615e
---

# [AndroidJNI](AndroidJNI.md).CallBooleanMethodUnsafe

## Declaration

```csharp
public static bool CallBooleanMethodUnsafe(IntPtr obj,
IntPtr methodID,
jvalue* args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
