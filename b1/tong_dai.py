
"""
Nghiệp vụ hàng chờ cuộc gọi tổng đài Mobifone.
Cuộc gọi được xử lý theo nguyên tắc FIFO.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi: thêm ở tail, lấy ở head."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0
        self.issued = 0

    def enqueue(self, value):
        """Thêm phần tử vào cuối hàng."""
        new_node = Node(value)

        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self._size += 1

    def dequeue(self):
        """Lấy phần tử đầu hàng."""
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")

        value = self.head.value
        self.head = self.head.next
        self._size -= 1

        # Nếu lấy phần tử cuối cùng thì đưa cả hai về None.
        if self.head is None:
            self.tail = None

        return value

    def peek(self):
        """Xem phần tử đầu hàng nhưng không lấy ra."""
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")

        return self.head.value

    def is_empty(self):
        """Kiểm tra hàng đợi có rỗng không."""
        return self.head is None

    def size(self):
        """Trả về số phần tử."""
        return self._size


def incoming(queue, phone_text):
    """
    Tiếp nhận cuộc gọi mới.
    Số điện thoại phải có 10 chữ số và bắt đầu bằng 0.
    """

    phone = phone_text.strip()

    # Kiểm tra số điện thoại.
    if len(phone) != 10 or phone[0] != "0":
        raise ValueError(
            "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"
        )

    for char in phone:
        if char < "0" or char > "9":
            raise ValueError(
                "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"
            )

    # Kiểm tra số điện thoại đang chờ.
    current = queue.head

    while current is not None:
        if current.value[1] == phone:
            raise ValueError(f"Số {phone} đang trong hàng chờ")

        current = current.next

    # Cấp mã mới, không sử dụng lại mã cũ.
    queue.issued += 1
    call_id = "CG" + str(queue.issued).zfill(3)

    call = (call_id, phone)
    queue.enqueue(call)

    return call


def answer(queue):
    """Nhận cuộc gọi đầu hàng."""
    if queue.is_empty():
        raise ValueError("Không có cuộc gọi đang chờ")

    return queue.dequeue()


def make_queue():
    """Hàng chờ mẫu 3 cuộc gọi."""
    queue = LinkedQueue()

    for phone in ["0901234567", "0912000111", "0388765432"]:
        incoming(queue, phone)

    return queue


def waiting(queue):
    """Trả về danh sách cuộc gọi đang chờ."""
    result = []
    current = queue.head

    while current is not None:
        result.append(current.value)
        current = current.next

    return result
