# height = [1, 8, 6, 2, 5, 4, 8, 3, 8]
height = [5, 5, 5, 5, 5]

left = 0
right = len(height) - 1
max_area = 0
while left < right:
    min_height = min(height[left], height[right])
    distance = right - left
    if distance == 0:
        break

    max_area = max(max_area, min_height * distance)

    if height[left] < height[right]:
        left += 1
    else:
        right -= 1

print(max_area)
