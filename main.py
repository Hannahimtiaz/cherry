import re
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    answer: str

def solve_math(query: str) -> str:
    query_lower = query.lower()
    
    # Extract numbers
    numbers = re.findall(r'-?\d+', query)
    if len(numbers) != 2:
        return "Invalid query."
        
    num1, num2 = int(numbers[0]), int(numbers[1])
    
    # Remove numbers to find the operator safely (avoids negative signs in numbers confusing subtraction)
    query_no_nums = re.sub(r'-?\d+', '', query_lower)
    
    if re.search(r'\+|\bplus\b|\badd\b|\bsum\b', query_no_nums):
        ans = num1 + num2
        return f"The sum is {ans}."
    elif re.search(r'-|\bminus\b|\bsubtract\b|\bdifference\b', query_no_nums):
        ans = num1 - num2
        return f"The difference is {ans}."
    elif re.search(r'\*|\bx\b|\btimes\b|\bmultiply\b|\bproduct\b', query_no_nums):
        ans = num1 * num2
        return f"The product is {ans}."
    elif re.search(r'/|\bdivided by\b|\bdivide\b|\bquotient\b', query_no_nums):
        if num2 == 0:
            return "Invalid query."
        ans = num1 / num2
        if isinstance(ans, float) and ans.is_integer():
            ans = int(ans)
        elif isinstance(ans, float):
            # For floating point formatting, avoid unnecessary trailing zeros
            ans = round(ans, 4)
            if ans.is_integer():
                ans = int(ans)
        return f"The quotient is {ans}."
    
    return "Invalid query."

@app.post("/v1/answer", response_model=QueryResponse)
async def get_answer(request: QueryRequest):
    try:
        answer_text = solve_math(request.query)
        return QueryResponse(answer=answer_text)
    except Exception:
        return QueryResponse(answer="Invalid query.")
