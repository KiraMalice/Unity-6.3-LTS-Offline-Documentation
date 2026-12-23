---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty-intValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty-intValue.html"
source_sha256: 0a2a6a384641a124a8975f9382911643d22376a08f4c9e5b8555922f674e9b45
---

# [SerializedProperty](SerializedProperty.md).intValue

## Declaration

```csharp
public int intValue;
```

### Description

Value of an integer property.

Contains a valid value when [propertyType](SerializedProperty-propertyType.md) is [SerializedPropertyType.Integer](SerializedPropertyType.Integer.md) and the underlying type is signed 32 bit or smaller (e.g. sbyte, short and int).
It is also appropriate for small unsigned types (ushort and byte). For 32 bit unsigned fields use [uintValue](SerializedProperty-uintValue.md) instead.
And if you are accessing 64 bit integers use [longValue](SerializedProperty-longValue.md) or [ulongValue](SerializedProperty-ulongValue.md) instead.   
   
When assigning a value to [intValue](SerializedProperty-intValue.md), the value is clamped in the range of the property's declared type. For example, a property that is declared as a byte is clamped between 0 and 255.  
  
 Additional resources: [intValue](SerializedProperty-intValue.md), [uintValue](SerializedProperty-uintValue.md), [longValue](SerializedProperty-longValue.md), [propertyType](SerializedProperty-propertyType.md), [SerializedPropertyType.Integer](SerializedPropertyType.Integer.md).

```csharp
using System;
using System.Text;
using UnityEditor;
using UnityEngine;

public class IntegerTypeExample : ScriptableObject
{
    public sbyte m_sbyte = SByte.MinValue;
    public byte m_byte = Byte.MaxValue;
    public short m_short = Int16.MinValue;
    public ushort m_ushort = UInt16.MaxValue;
    public int m_int = Int32.MinValue;
    public uint m_uint = UInt32.MaxValue;
    public long m_long = Int64.MinValue;
    public ulong m_ulong  = UInt64.MaxValue;

    [MenuItem("Example/SerializedProperty Integer Access APIs")]
    static void TestMethod()
    {
        // This example demonstrates how to access the full range of each C# integer type via SerializedProperty

        IntegerTypeExample obj = ScriptableObject.CreateInstance<IntegerTypeExample>();
        SerializedObject sObj = new SerializedObject(obj);

        var sb = new StringBuilder();
        sb.AppendLine($"m_sbyte  : {sObj.FindProperty("m_sbyte").intValue}");
        sb.AppendLine($"m_byte   : {sObj.FindProperty("m_byte").uintValue}"); // or intValue
        sb.AppendLine($"m_short  : {sObj.FindProperty("m_short").intValue}");
        sb.AppendLine($"m_ushort : {sObj.FindProperty("m_ushort").uintValue}"); // or intValue
        sb.AppendLine($"m_int    : {sObj.FindProperty("m_int").intValue}");
        sb.AppendLine($"m_uint   : {sObj.FindProperty("m_uint").uintValue}");
        sb.AppendLine($"m_long   : {sObj.FindProperty("m_long").longValue}");
        sb.AppendLine($"m_ulong  : {sObj.FindProperty("m_ulong").ulongValue}");

        Debug.Log(sb.ToString());
    }
}
```
