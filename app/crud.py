from sqlalchemy.orm import Session

from app.models import Customer, Conversation, Message


# =========================
# Customer Operations
# =========================

def create_customer(
    db: Session,
    name: str = None,
    email: str = None
):
    customer = Customer(
        name=name,
        email=email
    )

    db.add(customer)
    db.commit()
    db.refresh(customer)

    return customer


def get_customer(db: Session, customer_id: int):
    return db.query(Customer).filter(
        Customer.id == customer_id
    ).first()


# =========================
# Conversation Operations
# =========================

def create_conversation(db: Session, customer_id: int):
    conversation = Conversation(
        customer_id=customer_id
    )

    db.add(conversation)
    db.commit()
    db.refresh(conversation)

    return conversation


def get_conversation(
    db: Session,
    conversation_id: int,
    customer_id: int
):
    return db.query(Conversation).filter(
        Conversation.id == conversation_id,
        Conversation.customer_id == customer_id
    ).first()


# =========================
# Message Operations
# =========================

def create_message(
    db: Session,
    conversation_id: int,
    role: str,
    content: str
):
    message = Message(
        conversation_id=conversation_id,
        role=role,
        content=content
    )

    db.add(message)
    db.commit()
    db.refresh(message)

    return message


def get_conversation_messages(
    db: Session,
    conversation_id: int
):
    return db.query(Message).filter(
        Message.conversation_id == conversation_id
    ).order_by(Message.created_at).all()
