from project import get_ear

def test_get_ear():
    
    class Point:
        def __init__(self, x, y):
            self.x = x
            self.y = y

    landmarks = [Point(0, 0)] * 500 
    eye_points = [33, 160, 158, 133, 153, 144]
    
    
    result = get_ear(landmarks, eye_points)
    assert isinstance(result, float) or isinstance(result, int)
