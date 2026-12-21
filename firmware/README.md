# Final firmware archive

`Yarab_firmware_source.zip` contains the sanitised `firmware/yarab/yarab.ino` source supplied by the author. The author identifies it as the working physical-controller baseline one day before submission.

The AP password is replaced with `SET_A_PRIVATE_PASSWORD`. Set a private value locally before compiling. Check the pin map and power connections against the actual robot.

## Rail travel conversion

The source contains a conversion of **7,537 counts over 850 mm**, equivalent to **8.8671 counts/mm**. The **850 mm is the permitted robot/carriage movement along the rail**, not the overall physical rail length. To describe the full rail assembly length, add the robot base diameter to the 850 mm travel allowance; the base diameter is not specified in this archive.

The configured conversion must not be confused with demonstrated full-stroke performance. The intermediate test log records short-range closed-loop tests and an approximately 15,008-count observed span, while the final full permitted travel was not established repeatably. Do not interpret the full-rail assembly length as 850 mm.

This is a source snapshot, not a safety-certified or turnkey release.
