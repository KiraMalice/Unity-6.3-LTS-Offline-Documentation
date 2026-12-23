---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStringMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStringMethodUnsafe.html"
source_sha256: 9e4feff43dd322f737f762865087ba675023b7c08ea8bf93ad5ab57f8ea697b0
---

# [AndroidJNI](AndroidJNI.md).CallStringMethodUnsafe

## Declaration

```csharp
public static string CallStringMethodUnsafe(IntPtr obj,
IntPtr methodID,
jvalue* args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

This is a convenience function that calls CallObjectMethod() with the same parameters, but creates a managed string from the result.  
  
Additional resources: [AndroidJNI.CallObjectMethodUnsafe](AndroidJNI.CallObjectMethodUnsafe.md).
