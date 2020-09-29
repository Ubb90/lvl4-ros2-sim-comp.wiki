 ```
 So ultimately there is some variation on the answer here - depending on how you're developing your project, there could be some variations on the answers:

    If you're developing in Unity, the SteamVR plugin automatically adjusts for the position so the developer doesn't have to retrieve the data. If you need to retrieve the data manually, you can do so via a camera object or via API.
    The Z-Axis direction depends on your pipeline. If using Unity, +Z is forward facing (away from the user) and is left handed coordinate system.
        In OpenVR's, the forward facing direction is (away from the user)  is -Z because it's based on a right handed system.
    The X axis origin is direct between the center of the two lenses.
    The Y axis origin also passes through the center points of the two lenses.
    The Z axis is offset from a plane along the center axis' of the lenses. The offset is towards the the user and has a specific value for each HMD:
        The offset is 16mm towards the user for Vive
        The offset is 14mm towards the user for Vive Pro
```
source [Vive Forum](https://forum.vive.com/topic/7214-positions-and-orientations-of-hmdtracker-and-world-coordinate-system/?do=findComment&comment=31810)
More detail in [Origin](Origin.pdf)