---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetBooleanArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetBooleanArrayElement.html"
source_sha256: 558f3e7e236d026d070a8c910605569825ed2bcc0e6414a558b64dae0ae3e57c
---

# [AndroidJNI](AndroidJNI.md).GetBooleanArrayElement

## Declaration

```csharp
public static bool GetBooleanArrayElement(IntPtr array,
int index);
```

### Description

Returns the value of one element of a primitive array.

This function is a special case of GetBooleanArrayRegion(), called with region size set to 1.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
