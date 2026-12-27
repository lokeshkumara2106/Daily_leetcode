class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer<0 or (timer>0 and timer<30) or timer>90:
            return "Invalid"
        if timer ==0:
            return "Green"
        elif timer==30:
            return "Orange"
        else:
            return "Red"